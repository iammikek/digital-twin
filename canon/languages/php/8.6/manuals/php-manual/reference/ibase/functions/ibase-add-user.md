<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-add-user.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_add_user

Add a user to a security database

# Description

    bool ibase_add_user(resource $service_handle, string $user_name, string $password, [string $first_name], [string $middle_name], [string $last_name])

# Parameters

`service_handle`  
The handle on the database server service.

`user_name`  
The login name of the new database user.

`password`  
The password of the new user.

`first_name`  
The first name of the new database user.

`middle_name`  
The middle name of the new database user.

`last_name`  
The last name of the new database user.

# Return Values

# See Also

ibase_modify_user

ibase_delete_user
