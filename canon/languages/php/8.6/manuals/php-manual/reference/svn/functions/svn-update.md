<!-- Source: PHP Documentation, php/doc-en, reference/svn/functions/svn-update.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

svn_update

Update working copy

# Description

    int svn_update(string $path, [int $revno = SVN_REVISION_HEAD], [bool $recurse = true])

Update working copy at `path` to revision `revno`. If `recurse` is true, directories will be recursively updated.

# Parameters

`path`  
Path to local working copy.

`revno`  
Revision number to update to, default is `SVN_REVISION_HEAD`.

`recurse`  
Whether or not to recursively update directories.

# Return Values

Returns new revision number on success, returns `false` on failure.

# Examples

<div class="example">

<div class="title">

Basic example

</div>

This example demonstrates basic usage of this function:

```
<?php
echo svn_update(realpath('working-copy'));
?>

   
```

    234

       

</div>

# Notes

# See Also

svn_checkout

svn_commit

SVN documentation for svn update
