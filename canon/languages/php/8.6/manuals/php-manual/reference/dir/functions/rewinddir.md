<!-- Source: PHP Documentation, php/doc-en, reference/dir/functions/rewinddir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rewinddir

Rewind directory handle

# Description

    void rewinddir([resource $dir_handle = null])

Resets the directory stream indicated by `dir_handle` to the beginning of the directory.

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

closedir

dir

is_dir

glob

scandir
