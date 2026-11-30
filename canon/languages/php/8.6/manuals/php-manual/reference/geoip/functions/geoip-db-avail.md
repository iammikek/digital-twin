<!-- Source: PHP Documentation, php/doc-en, reference/geoip/functions/geoip-db-avail.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

geoip_db_avail

Determine if GeoIP Database is available

# Description

    bool geoip_db_avail(int $database)

The `geoip_db_avail` function returns if the corresponding GeoIP Database is available and can be opened on disk.

It does not indicate if the file is a proper database, only if it is readable.

# Parameters

`database`  
The database type as an integer. You can use the [various constants](#geoip.constants) defined with this extension (ie: GEOIP\_\*\_EDITION).

# Return Values

Returns `true` is database exists, `false` if not found, or `null` on error.

# Examples

<div class="example">

<div class="title">

A `geoip_db_avail` example

</div>

This will output the current database version string.

```
<?php

if (geoip_db_avail(GEOIP_COUNTRY_EDITION))
    print geoip_database_info(GEOIP_COUNTRY_EDITION);
?>

   
```

    GEO-106FREE 20080801 Build 1 Copyright (c) 2006 MaxMind LLC All Rights Reserved

       

</div>
