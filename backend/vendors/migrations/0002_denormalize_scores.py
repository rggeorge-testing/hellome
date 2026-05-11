from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("vendors", "0001_initial"),
    ]

    operations = [
        migrations.RemoveField(model_name="vendor", name="cost_score"),
        migrations.RemoveField(model_name="vendor", name="speed_score"),
        migrations.RemoveField(model_name="vendor", name="technical_score"),
        migrations.AddField(
            model_name="vendor",
            name="unit_cost",
            field=models.IntegerField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="vendor",
            name="delivery_weeks",
            field=models.IntegerField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="vendor",
            name="form_factor",
            field=models.CharField(
                blank=True,
                choices=[
                    ("fixed", "Fixed Site"),
                    ("vehicle_mounted", "Vehicle-Mounted"),
                    ("semi_portable", "Semi-Portable"),
                    ("man_portable", "Man-Portable"),
                    ("sidearm", "Sidearm / Wearable"),
                ],
                max_length=20,
                null=True,
            ),
        ),
        migrations.AddField(
            model_name="vendor",
            name="range_km",
            field=models.FloatField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="vendor",
            name="system_weight_kg",
            field=models.FloatField(blank=True, null=True),
        ),
    ]
