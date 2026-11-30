<!-- Source: PHP Documentation, php/doc-en, reference/yaz/functions/yaz-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

yaz_error

Returns error description

# Description

    string yaz_error(resource $id)

`yaz_error` returns an English text message corresponding to the last error number as returned by `yaz_errno`.

# Parameters

`id`  
The connection resource returned by `yaz_connect`.

# Return Values

Returns an error text message for server (last request), identified by parameter `id`. An empty string is returned if the last operation was successful.

# See Also

`yaz_errno`, `yaz_addinfo`
