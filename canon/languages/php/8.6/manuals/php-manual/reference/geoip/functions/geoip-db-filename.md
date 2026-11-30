<!-- Source: PHP Documentation, php/doc-en, reference/geoip/functions/geoip-db-filename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

geoip_db_filename

Returns the filename of the corresponding GeoIP Database

# Description

    string geoip_db_filename(int $database)

The `geoip_db_filename` function returns the filename of the corresponding GeoIP Database.

It does not indicate if the file exists or not on disk, only where the library is looking for the database.

# Parameters

`database`  
The database type as an integer. You can use the [various constants](#geoip.constants) defined with this extension (ie: GEOIP\_\*\_EDITION).

# Return Values

Returns the filename of the corresponding database, or `null` on error.

# Examples

<div class="example">

<div class="title">

A `geoip_db_filename` example

</div>

This will output the filename of the corresponding database.

```
<?php

print geoip_db_filename(GEOIP_COUNTRY_EDITION);

?>

   
```

    /usr/share/GeoIP/GeoIP.dat

       

</div>
