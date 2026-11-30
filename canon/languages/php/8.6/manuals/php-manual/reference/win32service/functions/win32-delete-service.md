<!-- Source: PHP Documentation, php/doc-en, reference/win32service/functions/win32-delete-service.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

win32_delete_service

Deletes a service entry from the SCM database

# Description

    void win32_delete_service(string $servicename, [string $machine = null])

Attempts to delete a service from the SCM database. Administrative privileges are required for this to succeed.

This function really just marks the service for deletion. If other processes (such as the Services Applet) are open, then the deletion will be deferred until those applications are closed. If a service is marked for deletion, further attempts to delete it will fail, and attempts to create a new service with that name will also fail.

# Parameters

`servicename`  
The short name of the service.

`machine`  
The optional machine name. If omitted, the local machine will be used.

# Return Values

Prior to version 1.0.0,

# Errors/Exceptions

A `ValueError` is thrown if the value of `servicename` parameter is empty.

A `Win32ServiceException` is thrown on error.

# Changelog

| Version | Description |
|----|----|
| PECL win32service 1.0.0 | Throws a `ValueError` on invalid data in parameters, previously `false` was returned. |
| PECL win32service 1.0.0 | Throws a `Win32ServiceException` on error, previously a [Win32 Error Code](#win32service.constants.errors) was returned. |
| PECL win32service 1.0.0 | The return type is now `void`, previously it was `mixed`. |

# Examples

<div class="example">

<div class="title">

A `win32_delete_service` example

</div>

Deletes the dummyphp service.

```
<?php
win32_delete_service('dummyphp');
?>

    
```

</div>

# See Also

`win32_create_service`, [Win32 Error Codes](#win32service.constants.errors)
