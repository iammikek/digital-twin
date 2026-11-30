<!-- Source: PHP Documentation, php/doc-en, reference/svn/functions/svn-checkout.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

svn_checkout

Checks out a working copy from the repository

# Description

    bool svn_checkout(string $repos, string $targetpath, [int $revision], [int $flags = 0])

Checks out a working copy from the repository at `repos` to `targetpath` at revision `revision`.

# Parameters

`repos`  
String URL path to directory in repository to check out.

`targetpath`  
String local path to directory to check out in to

`revision`  
Integer revision number of repository to check out. Default is HEAD, the most recent revision.

`flags`  
Any combination of `SVN_NON_RECURSIVE` and `SVN_IGNORE_EXTERNALS`.

# Return Values

# Examples

<div class="example">

<div class="title">

Basic example

</div>

This example demonstrates how to check out a directory from a repository to a directory named calc:

```
<?php
svn_checkout('http://www.example.com/svnroot/calc/trunk', dirname(__FILE__) . '/calc');
?>

   
```

The `dirname(__FILE__)` call is necessary in order to convert the calc relative path into an absolute one. If calc exists, you can also use `realpath` to retrieve an absolute path.

</div>

# Notes

# See Also

svn_add

svn_commit

svn_status

svn_update

SVN documentation on svn checkout
