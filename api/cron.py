import csv
import io
import time
import threading
from datetime import datetime
from django.utils import timezone
from django.core.mail import EmailMessage

def generate_and_send_report(schedule):
    from .models import Lead, Project, Invoice
    
    table_type = schedule.type.lower()
    if table_type == 'financials':
        records = Invoice.objects.all()
        fields = ['id', 'invoice_id', 'client_id', 'status', 'total']
    elif table_type == 'leads':
        records = Lead.objects.all()
        fields = ['id', 'name', 'company', 'status', 'value']
    elif table_type == 'projects':
        records = Project.objects.all()
        fields = ['id', 'name', 'client_name', 'status', 'progress']
    else:
        records = Invoice.objects.all()
        fields = ['id', 'invoice_id', 'client_id', 'status', 'total']

    if not records.exists():
        print(f"[Django Scheduler] No data found for report type: {schedule.type}")
        return

    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()
    for rec in records:
        writer.writerow({f: getattr(rec, f, '') for f in fields})

    csv_content = output.getvalue()
    subject = f"Automated Report: {schedule.type} ({schedule.frequency})"
    body = (
        f"Hello,\n\n"
        f"Attached is your requested {schedule.frequency} report for {schedule.type}.\n\n"
        f"Regards,\n"
        f"RKR Solutions System (Django Engine)"
    )

    try:
        email = EmailMessage(
            subject=subject,
            body=body,
            from_email='"RKR Solutions System" <admin@rkrsolutions.com>',
            to=[schedule.email]
        )
        email.attach(f"{schedule.type}_report.csv", csv_content, 'text/csv')
        email.send(fail_silently=False)
        print(f"[Django Scheduler] Report sent successfully to {schedule.email} ({schedule.type})")

        # Update last sent timestamp
        schedule.last_sent = timezone.now().isoformat()
        schedule.save(update_fields=['last_sent'])
    except Exception as e:
        print(f"[Django Scheduler] Error sending report email: {e}")


def check_and_run_schedules():
    from .models import Schedule
    try:
        schedules = Schedule.objects.all()
        now = datetime.now()
        for schedule in schedules:
            last_sent = None
            if schedule.last_sent:
                try:
                    last_sent = datetime.fromisoformat(schedule.last_sent.replace('Z', '+00:00')).replace(tzinfo=None)
                except Exception:
                    last_sent = None

            minutes_since_last = (now - last_sent).total_seconds() / 60 if last_sent else 999999

            # Send if it hasn't been sent in the last 2 minutes (exact server.js logic)
            if minutes_since_last >= 2:
                print(f"[Django Scheduler] Triggering report generation for {schedule.email} ({schedule.type})")
                generate_and_send_report(schedule)
    except Exception:
        pass


def start_scheduler():
    def loop():
        time.sleep(5)  # initial wait for django ready
        while True:
            try:
                check_and_run_schedules()
            except Exception as e:
                print(f"[Django Scheduler] Scheduler error: {e}")
            time.sleep(60)

    thread = threading.Thread(target=loop, daemon=True)
    thread.start()
    print("[Django Scheduler] Background report scheduler active.")
