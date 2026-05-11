import uuid
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Technology",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("name", models.CharField(max_length=100)),
                ("category", models.CharField(max_length=50)),
            ],
            options={
                "verbose_name_plural": "technologies",
                "ordering": ["category", "name"],
            },
        ),
        migrations.CreateModel(
            name="Vendor",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("name", models.CharField(max_length=200)),
                ("description", models.TextField()),
                ("website", models.URLField(blank=True, null=True)),
                ("cost_score", models.FloatField(blank=True, null=True)),
                ("speed_score", models.FloatField(blank=True, null=True)),
                ("technical_score", models.FloatField(blank=True, null=True)),
                ("technologies", models.ManyToManyField(blank=True, related_name="vendors", to="vendors.technology")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={
                "ordering": ["name"],
            },
        ),
        migrations.CreateModel(
            name="Requirement",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("requirement_text", models.TextField()),
                ("category", models.CharField(max_length=50)),
                ("importance", models.IntegerField(default=3)),
                ("hard_requirement", models.BooleanField(default=False)),
            ],
            options={
                "ordering": ["-hard_requirement", "-importance"],
            },
        ),
    ]
