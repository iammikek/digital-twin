<!-- Source: PHP Documentation, php/doc-en, reference/yaz/functions/yaz-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

yaz_close

Close YAZ connection

# Description

    bool yaz_close(resource $id)

Closes the connection given by parameter `id`.

> [!NOTE]
> This function will only close a non-persistent connection opened by setting the `persistent` option to `false` with `yaz_connect`.

# Parameters

`id`  
The connection resource returned by `yaz_connect`.

# Return Values

# See Also

`yaz_connect`
