<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimezone/getlocation.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeZone::getLocation

timezone_location_get

Returns location information for a timezone

# Description

    array DateTimeZone::getLocation()

    array timezone_location_get(DateTimeZone $object)

Returns location information for a timezone, including country code, latitude/longitude and comments.

# Parameters

# Return Values

Array containing location information about timezone.

# Examples

<div class="example">

<div class="title">

`DateTimeZone::getLocation` example

</div>

```
<?php
$tz = new DateTimeZone("Asia/Jakarta");
print_r($tz->getLocation());
print_r(timezone_location_get($tz));

    
```

    Array
    (
        [country_code] => ID
        [latitude] => -6.16667
        [longitude] => 106.8
        [comments] => Java, Sumatra
    )
    Array
    (
        [country_code] => ID
        [latitude] => -6.16667
        [longitude] => 106.8
        [comments] => Java, Sumatra
    )

        

</div>

The `country_code` elements contains the ISO 3166-1 alpha-2 country code for each entry. The `latitude` and `longitude` elements the coordinates of the named city from the time zone identifier, and `comments` contain (when not `false`) a hint of where in the given country this timezone applies. This information is suitable to present to end-users.

# See Also

DateTimeZone::listIdentifiers

to get a full or partial list of all supported timezone identifiers
