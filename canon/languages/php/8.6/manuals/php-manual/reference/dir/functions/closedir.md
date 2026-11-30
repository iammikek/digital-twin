<!-- Source: PHP Documentation, php/doc-en, reference/dir/functions/closedir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

closedir

Close directory handle

# Description

    void closedir([resource $dir_handle = null])

Closes the directory stream indicated by `dir_handle`.

# Parameters

`dir_handle`  
A directory handle `resource` previously opened with `opendir`. If `dir_handle` is `null` the last handle opened using `opendir` will be used.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Using `null` for `dir_handle` is now deprecated. Instead, the last opened directory handle should be explicitly provided. |
| 8.0.0 | `dir_handle` is now nullable. |

# Examples

For a complete example refer to the `opendir` documentation.

# See Also

opendir

readdir

rewinddir

dir

is_dir

glob

scandir
