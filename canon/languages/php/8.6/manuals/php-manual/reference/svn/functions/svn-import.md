<!-- Source: PHP Documentation, php/doc-en, reference/svn/functions/svn-import.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

svn_import

Imports an unversioned path into a repository

# Description

    bool svn_import(string $path, string $url, bool $nonrecursive)

Commits unversioned `path` into repository at `url`. If `path` is a directory and `nonrecursive` is `false`, the directory will be imported recursively.

# Parameters

`path`  
Path of file or directory to import.

`url`  
Repository URL to import into.

`nonrecursive`  
Whether or not to refrain from recursively processing directories.

# Return Values

# Examples

<div class="example">

<div class="title">

Basic example

</div>

This example demonstrates a basic use-case of this function. To import a directory named new-files into the repository at http://www.example.com/svnroot/incoming/abc, use:

```
<?php
svn_import(realpath('new-files'), 'http://www.example.com/svnroot/incoming/abc', false);
?>

   
```

</div>

# Notes

# See Also

svn_add

SVN documentation for svn import
