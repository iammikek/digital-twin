<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapserver/getfunctions.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapServer::getFunctions

Returns list of defined functions

# Description

    array SoapServer::getFunctions()

Returns a list of the defined functions in the SoapServer object. This method returns the list of all functions added by SoapServer::addFunction or SoapServer::setClass.

# Parameters

# Return Values

An `array` of the defined functions.

# Examples

<div class="example">

<div class="title">

`SoapServer::getFunctions` example

</div>

```
<?php
$server = new SoapServer(NULL, array("uri" => "http://test-uri"));
$server->addFunction(SOAP_FUNCTIONS_ALL);
if ($_SERVER["REQUEST_METHOD"] == "POST") {
  $server->handle();
} else {
  echo "This SOAP server can handle following functions: ";
  $functions = $server->getFunctions();
  foreach($functions as $func) {
    echo $func . "\n";
  }
}
?>

    
```

</div>

# See Also

SoapServer::\_\_construct, SoapServer::addFunction, SoapServer::setClass
