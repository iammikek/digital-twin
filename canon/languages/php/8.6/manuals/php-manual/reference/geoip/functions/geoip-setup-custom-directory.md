<!-- Source: PHP Documentation, php/doc-en, reference/geoip/functions/geoip-setup-custom-directory.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

geoip_setup_custom_directory

Set a custom directory for the GeoIP database

# Description

    void geoip_setup_custom_directory(string $path)

The `geoip_setup_custom_directory` function will change the default directory of the GeoIP database. This is equivalent to changing [geoip.custom_directory](#ini.geoip.custom-directory).

# Parameters

`path`  
The full path of where the GeoIP database is on disk.

# Return Values

# Examples

<div class="example">

<div class="title">

A `geoip_setup_custom_directory` example

</div>

This will change the GeoIP default database path.

```
<?php

geoip_setup_custom_directory('/some/other/path');

print geoip_db_filename(GEOIP_COUNTRY_EDITION);

?>

   
```

    /some/other/path/GeoIP.dat

       

</div>
