from typing import List, Optional
import attr


@attr.s
class ItemsResponse:
    items: List[dict] = attr.ib(
        validator=attr.validators.deep_iterable(
            member_validator=attr.validators.instance_of(dict),
            iterable_validator=attr.validators.instance_of(list),
        ),
    )


@attr.s
class FilteredItemsResponse:
    items: List[dict] = attr.ib(
        validator=attr.validators.deep_iterable(
            member_validator=attr.validators.instance_of(dict),
            iterable_validator=attr.validators.instance_of(list),
        ),
        default=attr.Factory(list)
    )
    total_count: int = attr.ib(default=0, validator=attr.validators.instance_of(int))
    filtered_count: int = attr.ib(default=0, validator=attr.validators.instance_of(int))

