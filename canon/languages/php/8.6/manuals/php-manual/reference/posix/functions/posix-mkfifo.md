<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-mkfifo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_mkfifo

Create a fifo special file (a named pipe)

# Description

    bool posix_mkfifo(string $filename, int $permissions)

`posix_mkfifo` creates a special `FIFO` file which exists in the file system and acts as a bidirectional communication endpoint for processes.

# Parameters

`filename`  
Path to the `FIFO` file.

`permissions`  
The second parameter `permissions` has to be given in octal notation (e.g. 0644). The permission of the newly created `FIFO` also depends on the setting of the current `umask`. The permissions of the created file are (mode & ~umask).

# Return Values
