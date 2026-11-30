<!-- Source: PHP Documentation, php/doc-en, reference/gender/gender/country.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Gender\Gender::country

Get textual country representation

# Description

    array Gender\Gender::country(int $country)

Returns the textual representation of a country from a Gender class constant.

# Parameters

`country`  
A country ID specified by a `Gender\Gender` class constant.

# Return Values

Returns an array with the short and full names of the country on success .

# Examples

<div class="example">

<div class="title">

Using Gender\Gender::country

</div>

```
$gender = new Gender\Gender;
var_dump($gender->country(Gender\Gender::BRITAIN));

   
```

    array(2) {
      'country_short' =>
      string(2) "UK"
      'country' =>
      string(13) "Great Britain"
    }

       

</div>
