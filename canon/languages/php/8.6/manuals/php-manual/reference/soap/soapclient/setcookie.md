<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapclient/setcookie.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapClient::\_\_setCookie

Defines a cookie for SOAP requests

# Description

    void SoapClient::__setCookie(string $name, [string $value = null])

Defines a cookie to be sent along with the SOAP requests.

> [!NOTE]
> Calling this method will affect all following calls to `SoapClient` methods.

# Parameters

`name`  
The name of the cookie.

`value`  
The value of the cookie. If not specified, the cookie will be deleted.

# Return Values

# Changelog

| Version | Description              |
|---------|--------------------------|
| 8.0.0   | `value` is now nullable. |
