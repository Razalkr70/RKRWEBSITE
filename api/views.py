import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import transaction
from .models import Lead, Project, Invoice, Schedule

@csrf_exempt
def sync_data(request):
    """
    Exact mirror of Node.js Express /api/sync endpoint.
    Accepts JSON body: { leads, projects, invoices, schedules }
    Clears existing records and inserts new ones in a transaction.
    """
    if request.method == 'POST':
        try:
            body = json.loads(request.body.decode('utf-8'))
        except Exception as e:
            return JsonResponse({'success': False, 'error': f'Invalid JSON: {str(e)}'}, status=400)

        leads_data = body.get('leads')
        projects_data = body.get('projects')
        invoices_data = body.get('invoices')
        schedules_data = body.get('schedules')

        with transaction.atomic():
            if leads_data is not None:
                Lead.objects.all().delete()
                lead_objs = [
                    Lead(
                        id=str(item.get('id', '')),
                        name=item.get('name'),
                        company=item.get('company'),
                        status=item.get('status'),
                        value=float(item.get('value', 0) or 0)
                    )
                    for item in leads_data
                ]
                Lead.objects.bulk_create(lead_objs)

            if projects_data is not None:
                Project.objects.all().delete()
                project_objs = [
                    Project(
                        id=str(item.get('id', '')),
                        name=item.get('name'),
                        client_name=item.get('client_name'),
                        status=item.get('status'),
                        progress=int(item.get('progress', 0) or 0)
                    )
                    for item in projects_data
                ]
                Project.objects.bulk_create(project_objs)

            if invoices_data is not None:
                Invoice.objects.all().delete()
                invoice_objs = [
                    Invoice(
                        id=str(item.get('id', '')),
                        invoice_id=item.get('invoice_id'),
                        client_id=item.get('client_id'),
                        status=item.get('status'),
                        total=float(item.get('total', 0) or 0)
                    )
                    for item in invoices_data
                ]
                Invoice.objects.bulk_create(invoice_objs)

            if schedules_data is not None:
                Schedule.objects.all().delete()
                schedule_objs = [
                    Schedule(
                        type=item.get('type', ''),
                        frequency=item.get('frequency', ''),
                        email=item.get('email', ''),
                        last_sent=item.get('last_sent')
                    )
                    for item in schedules_data
                ]
                Schedule.objects.bulk_create(schedule_objs)

        return JsonResponse({'success': True, 'message': 'Data synced to database successfully'})

    elif request.method == 'GET':
        return JsonResponse({
            'leads': [l.to_dict() for l in Lead.objects.all()],
            'projects': [p.to_dict() for p in Project.objects.all()],
            'invoices': [i.to_dict() for i in Invoice.objects.all()],
            'schedules': [s.to_dict() for s in Schedule.objects.all()],
        })

    return JsonResponse({'error': 'Method not allowed'}, status=405)


def leads_list(request):
    leads = [lead.to_dict() for lead in Lead.objects.all()]
    return JsonResponse({'leads': leads})


def projects_list(request):
    projects = [project.to_dict() for project in Project.objects.all()]
    return JsonResponse({'projects': projects})


def invoices_list(request):
    invoices = [invoice.to_dict() for invoice in Invoice.objects.all()]
    return JsonResponse({'invoices': invoices})


def schedules_list(request):
    schedules = [schedule.to_dict() for schedule in Schedule.objects.all()]
    return JsonResponse({'schedules': schedules})
