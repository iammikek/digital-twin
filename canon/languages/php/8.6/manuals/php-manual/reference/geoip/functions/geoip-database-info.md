<!-- Source: PHP Documentation, php/doc-en, reference/geoip/functions/geoip-database-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

geoip_database_info

Get GeoIP Database information

# Description

    string geoip_database_info([int $database = GEOIP_COUNTRY_EDITION])

The `geoip_database_info` function returns the corresponding GeoIP Database version as it is defined inside the binary file.

If this function is called without arguments, it returns the version of the GeoIP Free Country Edition.

# Parameters

`database`  
The database type as an integer. You can use the [various constants](#geoip.constants) defined with this extension (ie: GEOIP\_\*\_EDITION).

# Return Values

Returns the corresponding database version, or `null` on error.

# Examples

<div class="example">

<div class="title">

A `geoip_database_info` example

</div>

This will output information regarding the database.

```
<?php
print geoip_database_info(GEOIP_COUNTRY_EDITION);
?>

   
```

    GEO-106FREE 20060801 Build 1 Copyright (c) 2006 MaxMind LLC All Rights Reserved

       

</div>
