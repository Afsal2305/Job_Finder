from django.db import migrations

def fix_invalid_employers(apps, schema_editor):
    Job = apps.get_model('jobs', 'Job')
    User = apps.get_model('auth', 'User')
    for job in Job.objects.filter(employer_id__isnull=False):
        if not User.objects.filter(id=job.employer_id).exists():
            job.delete()

class Migration(migrations.Migration):
    dependencies = [
        ('jobs', '0007_remove_job_salary_alter_job_employer'),
    ]

    operations = [
        migrations.RunPython(fix_invalid_employers),
    ]
