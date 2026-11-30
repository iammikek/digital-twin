<!-- Source: PHP Documentation, php/doc-en, reference/svn/functions/svn-delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

svn_delete

Delete items from a working copy or repository

# Description

    bool svn_delete(string $path, [bool $force = false])

Deletes the file, directory or symbolic link at `path` from the working directory. The item will be deleted from the repository the next time you call `svn_commit` on the working copy.

# Parameters

`path`  
Path of item to delete.

`force`  
If `true`, the file will be deleted even if it has local modifications. Otherwise, local modifications will result in a failure. Default is `false`

# Return Values

# Notes

# See Also

SVN documentation on svn delete
