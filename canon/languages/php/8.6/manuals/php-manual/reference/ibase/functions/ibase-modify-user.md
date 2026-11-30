<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-modify-user.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_modify_user

Modify a user to a security database

# Description

    bool ibase_modify_user(resource $service_handle, string $user_name, string $password, [string $first_name], [string $middle_name], [string $last_name])

# Parameters

`service_handle`  
The handle on the database server service.

`user_name`  
The login name of the database user to modify.

`password`  
The user's new password.

`first_name`  
The user's new first name.

`middle_name`  
The user's new middle name.

`last_name`  
The user's new last name.

# Return Values

# See Also

ibase_add_user

ibase_delete_user
