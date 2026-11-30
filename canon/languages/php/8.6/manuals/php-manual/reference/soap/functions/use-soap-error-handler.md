<!-- Source: PHP Documentation, php/doc-en, reference/soap/functions/use-soap-error-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

use_soap_error_handler

Set whether to use the SOAP error handler

# Description

    bool use_soap_error_handler([bool $enable = true])

This function sets whether or not to use the SOAP error handler in the SOAP server. It will return the previous value. If set to `true`, details of errors in a `SoapServer` application will be sent to the client as a SOAP fault message. If `false`, the standard PHP error handler is used. The default is to send error to the client as SOAP fault message.

# Parameters

`enable`  
Set to `true` to send error details to clients.

# Return Values

Returns the original value.

# See Also

`set_error_handler`, `set_exception_handler`
