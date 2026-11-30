<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapserver/addfunction.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapServer::addFunction

Adds one or more functions to handle SOAP requests

# Description

    void SoapServer::addFunction(array $functions)

Exports one or more functions for remote clients

# Parameters

`functions`  
To export one function, pass the function name into this parameter as a string.

To export several functions, pass an array of function names.

To export all the functions, pass an array of function names.

As of PHP 8.4.0, passing an `int` value (including `SOAP_FUNCTIONS_ALL`) is deprecated. Use `get_defined_functions` to retrieve all functions and pass them as an array instead.

> [!NOTE]
> `functions` must receive all input arguments in the same order as defined in the WSDL file (They should not receive any output parameters as arguments) and return one or more values. To return several values they must return an array with named output parameters.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Passing an `int` to SoapServer::addFunction, including `SOAP_FUNCTIONS_ALL`, has been deprecated. |

# Examples

<div class="example">

<div class="title">

`SoapServer::addFunction` example

</div>

```
<?php

function echoString($inputString)
{
    return $inputString;
}

$server->addFunction("echoString");

function echoTwoStrings($inputString1, $inputString2)
{
    return array("outputString1" => $inputString1,
                 "outputString2" => $inputString2);
}
$server->addFunction(array("echoString", "echoTwoStrings"));

$functions = array_merge(...get_defined_functions());
$server->addFunction($functions);

?>

    
```

</div>

# See Also

SoapServer::\_\_construct, SoapServer::setClass
