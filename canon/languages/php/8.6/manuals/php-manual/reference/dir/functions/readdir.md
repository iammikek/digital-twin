<!-- Source: PHP Documentation, php/doc-en, reference/dir/functions/readdir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

readdir

Read entry from directory handle

# Description

    string readdir([resource $dir_handle = null])

Returns the name of the next entry in the directory. The entries are returned in the order in which they are stored by the filesystem.

# Parameters

`dir_handle`  
A directory handle `resource` previously opened with `opendir`. If `dir_handle` is `null` the last handle opened using `opendir` will be used.

# Return Values

Returns the entry name on success,.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Using `null` for `dir_handle` is now deprecated. Instead, the last opened directory handle should be explicitly provided. |
| 8.0.0 | `dir_handle` is now nullable. |

# Examples

For a complete example refer to the `opendir` documentation.

# See Also

opendir

rewinddir

closedir

dir

is_dir

glob

scandir
