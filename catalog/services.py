from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.models import F

from .models import Collection, CollectionItem


@transaction.atomic
def add_collection_item(collection_id, rank, movie=None, series=None):

    # Validate rank
    if rank < 1:
        raise ValidationError("Rank must start from 1.")

    # Lock the collection
    collection = Collection.objects.select_for_update().get(
        id=collection_id
    )

    # Validate collection content type
    if collection.collection_type == 'movie':

        if movie is None or series is not None:
            raise ValidationError(
                "This collection accepts Movies only."
            )

        duplicate = CollectionItem.objects.filter(
            collection=collection,
            movie=movie
        ).exists()

    elif collection.collection_type == 'series':

        if series is None or movie is not None:
            raise ValidationError(
                "This collection accepts TV Series only."
            )

        duplicate = CollectionItem.objects.filter(
            collection=collection,
            series=series
        ).exists()

    else:
        raise ValidationError("Invalid collection type.")

    if duplicate:
        raise ValidationError(
            "This content already exists in this collection."
        )

    # Get the highest existing rank
    highest_rank = (
        CollectionItem.objects.filter(collection=collection)
        .order_by('-rank')
        .values_list('rank', flat=True)
        .first()
        or 0
    )

    # Shift existing items safely without unique-rank collisions
    if rank <= highest_rank:

        offset = highest_rank + 1

        items_to_shift = CollectionItem.objects.filter(
            collection=collection,
            rank__gte=rank
        )

        # Temporary move to higher ranks
        items_to_shift.update(
            rank=F('rank') + offset
        )

        # Move them back with a one-position increase
        CollectionItem.objects.filter(
            collection=collection,
            rank__gte=rank + offset
        ).update(
            rank=F('rank') - offset + 1
        )

    # Insert the new item
    item = CollectionItem(
        collection=collection,
        rank=rank,
        movie=movie,
        series=series
    )

    item.save()

    return item