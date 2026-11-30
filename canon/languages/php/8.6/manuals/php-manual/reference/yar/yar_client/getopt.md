<!-- Source: PHP Documentation, php/doc-en, reference/yar/yar_client/getopt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yar_Client::getOpt

Read a client option

# Description

    mixed Yar_Client::getOpt(int $name)

Returns the value previously set with Yar_Client::setOpt, or with the `options` parameter of Yar_Client::\_\_construct.

# Parameters

`name`  
One of the `YAR_OPT_*` constants, see Yar_Client::setOpt.

# Return Values

The option value, or `false` if the option has not been set on this client or the option name is unknown.

# Examples

<div class="example">

<div class="title">

Yar_Client::getOpt example

</div>

```
<?php
$client = new Yar_Client("http://api.example.com/operator.php");
$client->setOpt(YAR_OPT_TIMEOUT, 1000);

var_dump($client->getOpt(YAR_OPT_TIMEOUT));
var_dump($client->getOpt(YAR_OPT_PACKAGER));
?>

   
```

    int(1000)
    bool(false)

       

</div>

# See Also

Yar_Client::setOpt
