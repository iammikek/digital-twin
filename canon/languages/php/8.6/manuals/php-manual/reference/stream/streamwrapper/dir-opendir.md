<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamwrapper/dir-opendir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

streamWrapper::dir_opendir

Open directory handle

# Description

    bool streamWrapper::dir_opendir(string $path, int $options)

This method is called in response to `opendir`.

# Parameters

`path`  
Specifies the URL that was passed to `opendir`.

> [!NOTE]
> The URL can be broken apart with `parse_url`.

`options`  

# Return Values

# See Also

`opendir`, streamWrapper::dir_closedir, `parse_url`
