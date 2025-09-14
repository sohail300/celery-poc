from tasks import process
from apscheduler.schedulers.background import BlockingScheduler, BackgroundScheduler

scheduler = BlockingScheduler()


def run_process():
    result = process.delay(1, 2)
    print(f"Task submitted: {result.id}")


if __name__ == "__main__":
    scheduler.add_job(run_process, 'cron', second='*/2')
    scheduler.start()
