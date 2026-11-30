<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-generic-deinit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_generic_deinit

This function deinitializes an encryption module

# Description

    bool mcrypt_generic_deinit(resource $td)

This function terminates encryption specified by the encryption descriptor (`td`). It clears all buffers, but does not close the module. You need to call `mcrypt_module_close` yourself. (But PHP does this for you at the end of the script.)

# Parameters

`td`  
The encryption descriptor.

# Return Values

# See Also

mcrypt_module_open

mcrypt_generic_init
