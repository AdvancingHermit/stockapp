const baseUrl: string = "http://127.0.0.1:8000/"

export type Argument = string | number
export class Params extends Map<string, Argument> {}

function create_url_formatted_params(params: Params) : string {
    if (params == null || params.size == 0)
        return ""

    var args_string: string = ""
    params.forEach((value, key) => {
        args_string += "&" + key + "=" + value
    });

    const url_string: string = "?" + args_string.substring(1)
    return url_string
}

function create_header(auth_token: string | undefined = undefined) : Record<string, string> { 
    const headers: Record<string, string> = {
        "Content-Type": "application/json",
    }
    if (auth_token != undefined) {
        headers["Authorization"] = `Bearer ${auth_token}`
    }
    return headers
}

export async function send_get_request<T>(endpoint: string, auth_token: string | undefined = undefined, params: Params = new Params()) : Promise<T> {
    const url: string = baseUrl + endpoint + create_url_formatted_params(params)
    console.log(url)
    const headers = create_header(auth_token)
    const response = await fetch(url, {
        method: "GET", 
        headers
    })

    if (!response.ok) {
        const errBody = await response.json().catch(() => null)
        const detail = errBody?.message ?? errBody?.detail ?? response.statusText
        throw new Error(`API GET failed (${response.status}): ${detail}`)
    }

    const data = await response.json()
    return (typeof data === "string" ? JSON.parse(data) : data) as T
}

export async function send_post_request<T>(endpoint: string, jsonBody: string, auth_token: string | undefined = undefined, params: Params = new Params()) : Promise<T> {
    const url: string = baseUrl + endpoint + create_url_formatted_params(params)
    console.log(url)
    const headers = create_header(auth_token)

    const response = await fetch(url, {
        method: "POST",
        headers,
        body: jsonBody
    })

    if (!response.ok) {
        const errBody = await response.json().catch(() => null)
        const detail = errBody?.message ?? errBody?.detail ?? response.statusText
        throw new Error(`API POST failed (${response.status}): ${detail}`)
    }

    const result = await response.json()
    console.log("Success", result)
    return result as T
}