<!-- Source: PHP Documentation, php/doc-en, reference/svn/functions/svn-blame.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

svn_blame

Get the SVN blame for a file

# Description

    array svn_blame(string $repository_url, [int $revision_no = SVN_REVISION_HEAD])

Get the SVN blame of a file from a repository URL.

# Parameters

`repository_url`  
The repository URL.

`revision_no`  
The revision number.

# Return Values

An `array` of SVN blame information separated by line which includes the revision number, line number, line of code, author, and date.

# Examples

<div class="example">

<div class="title">

`svn_blame` example

</div>

```
<?php
$svnurl = 'http://svn.example.org/svnroot/foo/trunk/index.php';

print_r( svn_blame($svnurl) );

?>

   
```

    Array
    (
        [0] = Array
              (
               [rev] = 1
               [line_no] = 1
               [line] = Hello World
               [author] = joesmith
               [date] = 2007-07-02T05:51:26.628396Z
              )
        [1] = Array
              ...

       

</div>

# See Also

svn_diff

svn_logs

svn_status
