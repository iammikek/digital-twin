<!-- Source: PHP Documentation, php/doc-en, reference/svn/functions/svn-cat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

svn_cat

Returns the contents of a file in a repository

# Description

    string svn_cat(string $repos_url, [int $revision_no])

Returns the contents of the URL `repos_url` to a file in the repository, optionally at revision number `revision_no`.

# Parameters

`repos_url`  
String URL path to item in a repository.

`revision_no`  
Integer revision number of item to retrieve, default is the HEAD revision.

# Return Values

Returns the string contents of the item from the repository on success, and `false` on failure.

# Examples

<div class="example">

<div class="title">

Basic example

</div>

This example retrieves the contents of a file at revision 28:

```
<?php
$contents = svn_cat('http://www.example.com/svnroot/calc/gui.c', 28)
?>

   
```

</div>

# Notes

# See Also

svn_list

SVN documentation on svn cat
