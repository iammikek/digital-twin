<!-- Source: PHP Documentation, php/doc-en, reference/geoip/functions/geoip-country-code-by-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

geoip_country_code_by_name

Get the two letter country code

# Description

    string geoip_country_code_by_name(string $hostname)

The `geoip_country_code_by_name` function will return the two letter country code corresponding to a hostname or an IP address.

# Parameters

`hostname`  
The hostname or IP address whose location is to be looked-up.

# Return Values

Returns the two letter ISO country code on success, or `false` if the address cannot be found in the database.

# Examples

<div class="example">

<div class="title">

A `geoip_country_code_by_name` example

</div>

This will print where the host example.com is located.

```
<?php
$country = geoip_country_code_by_name('www.example.com');
if ($country) {
    echo 'This host is located in: ' . $country;
}
?>

   
```

    This host is located in: US

       

</div>

# Notes

> [!CAUTION]
> Please see <https://www.maxmind.com/en/iso3166> for a complete list of possible return values, including special codes.

# See Also

geoip_country_code3_by_name

geoip_country_name_by_name
