<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/chgrp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

chgrp

Changes file group

# Description

    bool chgrp(string $filename, string $group)

Attempts to change the group of the file `filename` to `group`.

Only the superuser may change the group of a file arbitrarily; other users may change the group of a file to any group of which that user is a member.

# Parameters

`filename`  
Path to the file.

`group`  
A group name or number.

# Return Values

# Examples

<div class="example">

<div class="title">

Changing a file's group

</div>

```
<?php
$filename = 'shared_file.txt';
$format = "%s's Group ID @ %s: %d\n";
printf($format, $filename, date('r'), filegroup($filename));
chgrp($filename, 8);
clearstatcache(); // do not cache filegroup() results
printf($format, $filename, date('r'), filegroup($filename));
?>

    
```

</div>

# Notes

> [!NOTE]
> On Windows, this function fails silently when applied on a regular file.

# See Also

`chown`, `chmod`
