<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauthprovider/setparam.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuthProvider::setParam

Set a parameter

# Description

    bool OAuthProvider::setParam(string $param_key, [mixed $param_val])

Sets a parameter.

# Parameters

`param_key`  
The parameter key.

`param_val`  
The optional parameter value.

To exclude a parameter from signature verification, set its value to `null`.

# Return Values

# See Also

OAuthProvider::addRequiredParameter
