<!-- Source: PHP Documentation, php/doc-en, reference/apache/functions/apache-child-terminate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

apache_child_terminate

Terminate apache process after this request

# Description

    void apache_child_terminate()

`apache_child_terminate` will register the Apache process executing the current PHP request for termination once execution of PHP code is completed. It may be used to terminate a process after a script with high memory consumption has been run as memory will usually only be freed internally but not given back to the operating system.

Works in the Apache, and FastCGI webservers.

# Parameters

# Return Values

# Notes

# See Also

`exit`
