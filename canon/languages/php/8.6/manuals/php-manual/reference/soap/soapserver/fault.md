<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapserver/fault.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapServer::fault

Issue SoapServer fault indicating an error

# Description

    void SoapServer::fault(string $code, string $string, [string $actor = ""], [mixed $details = null], [string $name = ""], [string $lang = ""])

Sends a response to the client of the current request indicating an error.

> [!NOTE]
> This can only be called when handling a request.

# Parameters

`code`  
The error code to return

`string`  
A brief description of the error

`actor`  
A string identifying the actor that caused the fault.

`details`  
More details of the fault

`name`  
The name of the fault. This can be used to select a name from a WSDL file.

`lang`  
The human language that the SoapFault is written in. This is only used for SOAP version 1.2.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | The optional parameter `lang` has been added in order to be compliant with the SOAP 1.2 specification. |

# See Also

SoapFault::\_\_construct
