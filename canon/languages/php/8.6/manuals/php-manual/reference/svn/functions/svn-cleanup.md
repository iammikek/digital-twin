<!-- Source: PHP Documentation, php/doc-en, reference/svn/functions/svn-cleanup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

svn_cleanup

Recursively cleanup a working copy directory, finishing incomplete operations and removing locks

# Description

    bool svn_cleanup(string $workingdir)

Recursively cleanup working copy directory `workingdir`, finishing any incomplete operations and removing working copy locks. Use when a working copy is in limbo and needs to be usable again.

# Parameters

`workingdir`  
String path to local working directory to cleanup

# Return Values

# Examples

<div class="example">

<div class="title">

Basic example

</div>

This example demonstrates clean up of a working copy in a directory named help-me:

```
<?php
svn_cleanup(realpath('help-me'));
?>

   
```

The `realpath` call is necessary due to SVN's quirky handling of relative paths.

</div>

# Notes

# See Also

update

SVN documentation on svn cleanup
