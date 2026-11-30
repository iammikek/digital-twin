<!-- Source: PHP Documentation, php/doc-en, reference/yar/yar_server_exception/gettype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yar_Server_Exception::getType

Retrieve exception's type

# Description

    string Yar_Server_Exception::getType()

When a remote method throws an exception, the server embeds the original exception in the response and the client re-throws it as a Yar_Server_Exception. This method returns the class name of that original exception.

# Parameters

# Return Values

The class name of the exception thrown by the remote service, or `"Yar_Exception_Server"` when the server-side exception carried no class name.

# Examples

<div class="example">

<div class="title">

Yar_Server_Exception::getType example

</div>

```
<?php
/* Server.php */
class Custom_Exception extends Exception {};

class API {
    public function throw_exception($name) {
        throw new Custom_Exception($name);
    }
}

$service = new Yar_Server(new API());
$service->handle();
?>

   
```

```
<?php
/* Client.php */
$client = new Yar_Client("http://api.example.com/operator.php");

try {
    $client->throw_exception("client");
} catch (Yar_Server_Exception $e) {
    var_dump($e->getType());
    var_dump($e->getMessage());
}
?>

   
```

    string(16) "Custom_Exception"
    string(6) "client"

       

</div>

# See Also

Yar_Client_Exception::getType
