<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapserver/setclass.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapServer::setClass

Sets the class which handles SOAP requests

# Description

    void SoapServer::setClass(string $class, mixed $args)

Exports all methods from specified class.

The object can be made persistent across request for a given PHP session with the SoapServer::setPersistence method.

# Parameters

`class`  
The name of the exported class.

`args`  
These optional parameters will be passed to the default class constructor during object creation.

# Return Values

# See Also

SoapServer::\_\_construct, SoapServer::addFunction, SoapServer::setPersistence
