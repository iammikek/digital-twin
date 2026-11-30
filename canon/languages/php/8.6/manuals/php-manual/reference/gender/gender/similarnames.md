<!-- Source: PHP Documentation, php/doc-en, reference/gender/gender/similarnames.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Gender\Gender::similarNames

Get similar names

# Description

    array Gender\Gender::similarNames(string $name, [int $country])

Get similar names for the given name and country.

# Parameters

`name`  
Name to check.

`country`  
Country id identified by Gender class constant. If ommited ANY_COUNTRY is used.

# Return Values

Returns an array with the similar names found.
