<!-- Source: PHP Documentation, php/doc-en, reference/image/functions/imagegrabwindow.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imagegrabwindow

Captures a window

# Description

    GdImage imagegrabwindow(int $handle, [bool $client_area = false])

Grabs a window or its client area using a windows handle (HWND property in COM instance)

> [!NOTE]
> This function is only available on Windows.

# Parameters

`handle`  
The HWND window ID.

`client_area`  
Include the client area of the application window.

# Return Values

Returns an image object on success, `false` on failure.

# Errors/Exceptions

E_NOTICE is issued if `handle` is invalid window handle. E_WARNING is issued if the Windows API is too old.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns a `GDImage` instance now; previously, a `resource` was returned. |
| 8.0.0 | `client_area` expects a `bool` now; previously it expected an `int`. |

# Examples

<div class="example">

<div class="title">

`imagegrabwindow` example

</div>

Capture a window (IE for example)

```
<?php
$browser = new COM("InternetExplorer.Application");
$handle = $browser->HWND;
$browser->Visible = true;
$im = imagegrabwindow($handle);
$browser->Quit();
imagepng($im, "iesnap.png");
?>

    
```

Capture a window (IE for example) but with its content

```
<?php
$browser = new COM("InternetExplorer.Application");
$handle = $browser->HWND;
$browser->Visible = true;
$browser->Navigate("https://libgd.github.io");

/* Still working? */
while ($browser->Busy) {
    com_message_pump(4000);
}
$im = imagegrabwindow($handle, 0);
$browser->Quit();
imagepng($im, "iesnap.png");
?>

    
```

</div>

# See Also

imagegrabscreen
