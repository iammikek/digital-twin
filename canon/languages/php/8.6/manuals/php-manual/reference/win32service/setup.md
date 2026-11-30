<!-- Source: PHP Documentation, php/doc-en, reference/win32service/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

The versions of Windows supported are the same as the Visual C++ redistributable package used to build PHP.

## Installation

<https://pecl.php.net/package/win32service>

## Security consideration

This extension needs administrator privileges for some actions such as [create](#function.win32-create-service), [delete](#function.win32-delete-service), [start](#function.win32-start-service), [stop](#function.win32-stop-service), [pause](#function.win32-pause-service) and [continue](#function.win32-continue-service). This requirement can cause an elevation of privileges if the service control is available from the web interface or remote control.

The ACL on the service can be set after adding it into SCM to delegate the current administration tasks to a non administrator account or service account.

As of Win32Service 1.1.0, service rights can be managed with PHP. The actual ACLs can be read with `win32_read_all_rights_access_service`, an access or deny right can be added with `win32_add_right_access_service`, or an access right can be removed with `win32_remove_right_access_service`.

It is recommended to update to Win32Service 1.1.0. For further instructions to manage rights without the extension (or a version prior to 1.1.0), see the [Microsoft Knowledge Base](https://www.betaarchive.com/wiki/index.php?title=Microsoft_KB_Archive/914392).
