<!-- Source: PHP Documentation, php/doc-en, reference/stomp/functions/stomp-connect-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stomp_connect_error

Returns a string description of the last connect error

# Description

    string stomp_connect_error()

Returns a string description of the last connect error.

# Parameters

# Return Values

A string that describes the error, or `null` if no error occurred.

# Examples

<div class="example">

<div class="title">

`stomp_connect_error` example

</div>

```
<?php
$link = stomp_connect('http://localhost:61613');

if(!$link) {
    die('Connection failed: ' . stomp_connect_error());
}
?>

   
```

    Connection failed: Invalid Broker URI scheme

       

</div>
