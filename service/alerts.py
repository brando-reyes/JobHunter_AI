
import time
import schedule

from service.scraper import get_jobs


def job_alert():
    print("\nBuscando nuevas ofertas de empleo...")

    jobs = get_jobs()

    if not jobs:
        print("No se encontraron ofertas o el servicio no está disponible.")
        return

    print(f"\nOfertas encontradas: {len(jobs)}")
    print("\nNuevos empleos encontrados:")

    for job in jobs:
        print(f"\nPuesto: {job['title']}")
        print(f"Habilidades: {', '.join(job['skills']) or 'No detectadas'}")


def start_alerts():
    schedule.every(6).hours.do(job_alert)

    print("Sistema de alertas iniciado.")
    print("Próxima búsqueda: dentro de 6 horas.")

    try:
        while True:
            schedule.run_pending()
            time.sleep(60)

    except KeyboardInterrupt:
        print("\nSistema de alertas detenido.")


if __name__ == "__main__":
    start_alerts()
