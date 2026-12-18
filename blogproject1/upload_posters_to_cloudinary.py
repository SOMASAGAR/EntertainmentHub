import os
import sys
import django
from pathlib import Path

# Project setup
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
os.chdir(PROJECT_ROOT)

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "blogproject1.settings"
)

django.setup()

import cloudinary
import cloudinary.api
import cloudinary.uploader

from django.conf import settings
from catalog.models import Movie, TVSeries


uploaded = 0
already_exists = 0
missing = 0
failed = 0


def upload_poster(image_field):

    global uploaded, already_exists, missing, failed

    if not image_field:
        return

    relative_path = image_field.name.replace("\\", "/")
    local_path = Path(settings.MEDIA_ROOT) / relative_path

    if not local_path.is_file():
        print(f"MISSING: {relative_path}")
        missing += 1
        return

    public_id = Path(relative_path).with_suffix("").as_posix()

    try:
        cloudinary.api.resource(
            public_id,
            resource_type="image"
        )

        print(f"ALREADY EXISTS: {relative_path}")
        already_exists += 1
        return

    except cloudinary.exceptions.NotFound:
        pass

    try:
        cloudinary.uploader.upload(
            str(local_path),
            public_id=public_id,
            resource_type="image",
            overwrite=False
        )

        print(f"UPLOADED: {relative_path}")
        uploaded += 1

    except Exception as error:
        print(f"FAILED: {relative_path} - {error}")
        failed += 1


print("\n========== MOVIE POSTERS ==========\n")

for movie in Movie.objects.exclude(poster=""):
    upload_poster(movie.poster)


print("\n========== TV SERIES POSTERS ==========\n")

for series in TVSeries.objects.exclude(poster=""):
    upload_poster(series.poster)


print("\n========== MIGRATION SUMMARY ==========")
print("Uploaded:", uploaded)
print("Already exists:", already_exists)
print("Missing:", missing)
print("Failed:", failed)
print("=======================================")