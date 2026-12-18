from django.core.files.storage import Storage
from django.conf import settings
from django.utils.deconstruct import deconstructible
import cloudinary.uploader
import cloudinary.api


@deconstructible
class CloudinaryMediaStorage(Storage):

    def _save(self, name, content):
        result = cloudinary.uploader.upload(
            content,
            public_id=name.rsplit('.', 1)[0],
            resource_type="image",
            overwrite=True
        )
        return name

    def url(self, name):
        return cloudinary.utils.cloudinary_url(
            name.rsplit('.', 1)[0],
            secure=True
        )[0]

    def exists(self, name):
        try:
            cloudinary.api.resource(
                name.rsplit('.', 1)[0],
                resource_type="image"
            )
            return True
        except Exception:
            return False