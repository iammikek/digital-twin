<!-- Source: PHP Documentation, php/doc-en, reference/svn/functions/svn-commit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

svn_commit

Sends changes from the local working copy to the repository

# Description

    array svn_commit(string $log, array $targets, [bool $recursive = true])

Commits changes made in the local working copy files enumerated in the `targets` array to the repository, with the log message `log`. Directories in the `targets` array will be recursively committed unless `recursive` is set to `false`.

> [!NOTE]
> This function does not have any parameters for specifying authentication, so a username and password must be set using `svn_auth_set_parameter`

# Parameters

`log`  
String log text to commit

`targets`  
Array of local paths of files to be committed

> [!WARNING]
> This parameter must be an array, a string for a single target is not acceptable.

`recursive`  
Boolean flag to disable recursive committing of directories in the `targets` array. Default is `true`.

# Return Values

Returns array in form of:

    array(
        0 => integer revision number of commit
        1 => string ISO 8601 date and time of commit
        2 => name of committer
    )

        

Returns `false` on failure.

# Examples

<div class="example">

<div class="title">

Basic example

</div>

This example commits the calculator directory to a repository, using the username Bob and the password abc123 (hopefully, his password is stronger):

```
<?php
svn_auth_set_parameter(SVN_AUTH_PARAM_DEFAULT_USERNAME, 'Bob');
svn_auth_set_parameter(SVN_AUTH_PARAM_DEFAULT_PASSWORD, 'abc123');
var_dump(svn_commit('Log message of Bob\'s commit', array(realpath('calculator'))));
?>

   
```

    array(
      0 => 1415,
      1 => '2007-05-26T01:44:28.453125Z',
      2 => 'Bob'
    )

       

</div>

# Notes

# See Also

svn_auth_set_parameter

SVN documentation on svn commit
