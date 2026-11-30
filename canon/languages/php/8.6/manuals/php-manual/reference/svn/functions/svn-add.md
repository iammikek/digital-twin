<!-- Source: PHP Documentation, php/doc-en, reference/svn/functions/svn-add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

svn_add

Schedules the addition of an item in a working directory

# Description

    bool svn_add(string $path, [bool $recursive = true], [bool $force = false])

Adds the file, directory or symbolic link at `path` to the working directory. The item will be added to the repository the next time you call `svn_commit` on the working copy.

# Parameters

`path`  
Path of item to add.

`recursive`  
If item is directory, whether or not to recursively add all of its contents. Default is `true`

`force`  
If true, Subversion will recurse into already versioned directories in order to add unversioned files that may be hiding in those directories. Default is `false`

# Return Values

# Examples

<div class="example">

<div class="title">

`svn_add` example

</div>

In a working directory where `svn status` returns:

    $ svn status
    ?      foobar.txt

       

...this code:

```
<?php
svn_add('foobar.txt');
?>

   
```

...will schedule `foobar.txt` for addition into the repository.

</div>

# Notes

# See Also

SVN documentation on svn add
