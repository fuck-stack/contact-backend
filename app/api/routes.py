from fastapi import APIRouter, Depends, Request, BackgroundTasks, HTTPException
from app.models.contact import ContactRequest, ContactResponse
from app.services.email_service import EmailService
from app.services.ai_service import AIService
from app.services.stats_service import StatsService
from app.core.rate_limiter import RateLimiter
from app.core.logging import logger

router = APIRouter()

@router.post("/contact", response_model=ContactResponse)
async def submit_contact(
    request: Request,
    data: ContactRequest,
    background_tasks: BackgroundTasks,
    rate_limiter: RateLimiter = Depends(),
    ai_service: AIService = Depends(),
    email_service: EmailService = Depends(),
    stats_service: StatsService = Depends()
):
    # 1. Rate limiting
    client_ip = request.client.host
    rate_limiter.check(client_ip)

    # 2. AI анализ и генерация ответа
    sentiment = ai_service.analyze_sentiment(data.comment)
    reply = ai_service.generate_reply(data.comment)

    # 3. Отправка писем в фоне (чтобы не задерживать ответ)
    background_tasks.add_task(email_service.send_owner_email, data, sentiment, reply)
    background_tasks.add_task(email_service.send_user_email, data, reply)

    # 4. Запись статистики
    stats_service.add_record(data, sentiment)

    # 5. Логирование
    logger.info(f"Contact from {data.email} | IP: {client_ip} | Sentiment: {sentiment}")

    return ContactResponse(
        status="ok",
        message="Ваше обращение принято. Мы ответим вам в ближайшее время.",
        sentiment=sentiment,
        generated_reply=reply
    )

@router.get("/health")
async def health():
    return {"status": "ok"}

@router.get("/metrics")
async def metrics(stats_service: StatsService = Depends()):
    return stats_service.get_metrics()