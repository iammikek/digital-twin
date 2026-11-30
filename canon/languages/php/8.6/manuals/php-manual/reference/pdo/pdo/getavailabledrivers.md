<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdo/getavailabledrivers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDO::getAvailableDrivers

pdo_drivers

Return an array of available PDO drivers

# Description

    array PDO::getAvailableDrivers()

    array pdo_drivers()

This function returns all currently available PDO drivers which can be used in the `DSN` parameter of PDO::\_\_construct.

# Parameters

# Return Values

PDO::getAvailableDrivers returns an array of PDO driver names. If no drivers are available, it returns an empty array.

# Examples

<div class="example">

<div class="title">

A PDO::getAvailableDrivers example

</div>

```
<?php
print_r(PDO::getAvailableDrivers());
?>

    
```

    Array
    (
        [0] => mysql
        [1] => sqlite
    )

        

</div>
