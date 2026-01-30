"""
Slack Reminder: Último día hábil del mes
Envía un recordatorio al canal #las-horasss si hoy es el último día hábil del mes.
"""

import os
import requests
from datetime import date, timedelta
import calendar


def get_last_business_day(year: int, month: int) -> date:
    """
    Calcula el último día hábil del mes (lunes a viernes).
    """
    # Último día del mes
    last_day = calendar.monthrange(year, month)[1]
    last_date = date(year, month, last_day)

    # Retroceder si cae en fin de semana
    while last_date.weekday() >= 5:  # 5=sábado, 6=domingo
        last_date -= timedelta(days=1)

    return last_date


def send_slack_message(webhook_url: str, message: str) -> bool:
    """
    Envía un mensaje a Slack via webhook.
    """
    payload = {
        "text": message,
        "link_names": 1  # Esto activa las menciones @channel, @here, @usuario
    }

    try:
        response = requests.post(webhook_url, json=payload)
        response.raise_for_status()
        print(f"✅ Mensaje enviado exitosamente")
        return True
    except requests.exceptions.RequestException as e:
        print(f"❌ Error enviando mensaje: {e}")
        return False


def main():
    webhook_url = os.environ.get("SLACK_WEBHOOK_URL")

    if not webhook_url:
        print("❌ Error: SLACK_WEBHOOK_URL no está configurada")
        exit(1)

    today = date.today()
    last_business_day = get_last_business_day(today.year, today.month)

    print(f"📅 Hoy: {today}")
    print(f"📅 Último día hábil del mes: {last_business_day}")

    if today == last_business_day:
        message = "<!channel> :lashorassss: Hoy es el último día hábil del mes. Recordá cargar y revisar tus horas y time off del mes."
        print(f"🔔 Es el último día hábil. Enviando reminder...")
        send_slack_message(webhook_url, message)
    else:
        print(f"ℹ️ No es el último día hábil. No se envía mensaje.")


if __name__ == "__main__":
    main()
