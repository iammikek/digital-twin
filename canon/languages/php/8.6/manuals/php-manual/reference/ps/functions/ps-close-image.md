<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-close-image.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_close_image

Closes image and frees memory

# Description

    void ps_close_image(resource $psdoc, int $imageid)

Closes an image and frees its resources. Once an image is closed it cannot be used anymore.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

`imageid`  
Resource identifier of the image as returned by `ps_open_image` or `ps_open_image_file`.

# Return Values

Returns `null` on success.

# See Also

`ps_open_image`, `ps_open_image_file`
