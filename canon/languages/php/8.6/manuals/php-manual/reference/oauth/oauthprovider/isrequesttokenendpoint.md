<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauthprovider/isrequesttokenendpoint.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuthProvider::isRequestTokenEndpoint

Sets isRequestTokenEndpoint

# Description

    void OAuthProvider::isRequestTokenEndpoint(bool $will_issue_request_token)

# Parameters

`will_issue_request_token`  
Sets whether or not it will issue a request token, thus determining if OAuthProvider::tokenHandler needs to be called.

# Return Values

# See Also

OAuthProvider::setRequestTokenPath

OAuthProvider::reportProblem
