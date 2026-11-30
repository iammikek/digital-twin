<!-- Source: PHP Documentation, php/doc-en, reference/yaz/functions/yaz-addinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

yaz_addinfo

Returns additional error information

# Description

    string yaz_addinfo(resource $id)

Returns additional error information for the last request on the server.

With some servers, this function may return the same string as `yaz_error`.

# Parameters

`id`  
The connection resource returned by `yaz_connect`.

# Return Values

A string containing additional error information or an empty string if the last operation was successful or if no additional information was provided by the server.

# See Also

`yaz_error`, `yaz_errno`
