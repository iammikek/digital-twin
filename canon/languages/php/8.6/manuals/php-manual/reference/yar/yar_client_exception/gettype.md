<!-- Source: PHP Documentation, php/doc-en, reference/yar/yar_client_exception/gettype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yar_Client_Exception::getType

Retrieve exception's type

# Description

    string Yar_Client_Exception::getType()

Returns the type of the exception. Client-side exceptions are raised by the client itself (transport failures, protocol errors and so on), so the type is always the fixed string `"Yar_Exception_Client"`. Use Exception::getCode to tell the individual failure apart; the code is one of the `YAR_ERR_*` constants.

# Parameters

# Return Values

Returns `"Yar_Exception_Client"`.

# Examples

<div class="example">

<div class="title">

Yar_Client_Exception::getType example

</div>

```
<?php
$client = new Yar_Client("http://api.example.com/operator.php");

try {
    $client->some_method("parameter");
} catch (Yar_Client_Exception $e) {
    var_dump($e->getType());
    var_dump($e->getCode());
}
?>

   
```

    string(20) "Yar_Exception_Client"
    int(16)

       

</div>

# See Also

Yar_Server_Exception::getType
