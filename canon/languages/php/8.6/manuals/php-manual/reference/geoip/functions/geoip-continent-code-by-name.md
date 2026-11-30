<!-- Source: PHP Documentation, php/doc-en, reference/geoip/functions/geoip-continent-code-by-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

geoip_continent_code_by_name

Get the two letter continent code

# Description

    string geoip_continent_code_by_name(string $hostname)

The `geoip_continent_code_by_name` function will return the two letter continent code corresponding to a hostname or an IP address.

# Parameters

`hostname`  
The hostname or IP address whose location is to be looked-up.

# Return Values

Returns the two letter continent code on success, or `false` if the address cannot be found in the database.

| Code | Continent name |
|------|----------------|
| `AF` | Africa         |
| `AN` | Antarctica     |
| `AS` | Asia           |
| `EU` | Europe         |
| `NA` | North america  |
| `OC` | Oceania        |
| `SA` | South america  |

Continent codes

# Examples

<div class="example">

<div class="title">

A `geoip_continent_code_by_name` example

</div>

This will print where the host example.com is located.

```
<?php
$continent = geoip_continent_code_by_name('www.example.com');
if ($continent) {
    echo 'This host is located in: ' . $continent;
}
?>

   
```

     This host is located in: NA

       

</div>

# See Also

geoip_country_code_by_name
