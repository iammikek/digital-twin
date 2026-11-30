<!-- Source: PHP Documentation, php/doc-en, reference/svn/functions/svn-export.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

svn_export

Export the contents of a SVN directory

# Description

    bool svn_export(string $frompath, string $topath, [bool $working_copy = true], [int $revision_no = -1])

Export the contents of either a working copy or repository into a 'clean' directory.

# Parameters

`frompath`  
The path to the current repository.

`topath`  
The path to the new repository.

`working_copy`  
If `true`, it will export uncommitted files from the working copy.

# Return Values

# Examples

<div class="example">

<div class="title">

`svn_export` example

</div>

```
<?php
$working_dir     = '../';
$new_working_dir = '/home/user/devel/foo/trunk';

svn_export($working_dir, $new_working_dir);
?>

   
```

</div>

# See Also

svn_import
