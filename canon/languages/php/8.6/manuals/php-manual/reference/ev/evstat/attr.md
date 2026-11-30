<!-- Source: PHP Documentation, php/doc-en, reference/ev/evstat/attr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvStat::attr

Returns the values most recently detected by Ev

# Description

    array EvStat::attr()

Returns array of the values most recently detected by Ev

# Parameters

# Return Values

Returns array with the values most recently detect by Ev(without actual `stat` 'ing):

| Key         | Description                     |
|-------------|---------------------------------|
| `'dev'`     | ID of device containing file    |
| `'ino'`     | inode number                    |
| `'mode'`    | protection                      |
| `'nlink'`   | number of hard links            |
| `'uid'`     | user ID of owner                |
| `'size'`    | total size, in bytes            |
| `'gid'`     | group ID of owner               |
| `'rdev'`    | device ID (if special file)     |
| `'blksize'` | blocksize for file system I/O   |
| `'blocks'`  | number of 512B blocks allocated |
| `'atime'`   | time of last access             |
| `'ctime'`   | time of last status change      |
| `'mtime'`   | time of last modification       |

List for item keys of the array returned by EvStat::attr

See `stat(2)` man page for details.

# Examples

<div class="example">

<div class="title">

Monitor changes of /var/log/messages

</div>

```
<?php
// Use 10 second update interval.
$w = new EvStat("/var/log/messages", 8, function ($w) {
    echo "/var/log/messages changed\n";

    $attr = $w->attr();

    if ($attr['nlink']) {
        printf("Current size: %ld\n", $attr['size']);
        printf("Current atime: %ld\n", $attr['atime']);
        printf("Current mtime: %ld\n", $attr['mtime']);
    } else {
        fprintf(STDERR, "`messages` file is not there!");
        $w->stop();
    }
});

Ev::run();
?>

   
```

</div>

# See Also

EvStat::prev

EvStat::stat
