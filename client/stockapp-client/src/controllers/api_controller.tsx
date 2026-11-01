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

export async function send_get_request<T>(endpoint: string, params: Params) : Promise<T> {
    const url: string = baseUrl + endpoint + create_url_formatted_params(params)
    console.log(url)

    const response = await fetch(url)

    if (!response.ok) {
        if (response.status === 404) {
            throw new Error('Data not found')
        } else if (response.status === 500) {
            throw new Error('Server error')
        } else {
            throw new Error('Network response was not ok')
        }
    }
    const data = await response.json()
    const jsonResponse = JSON.parse(data)
    return jsonResponse as T
}

export async function send_post_request(endpoint: string, jsonBody: string, params: Params = new Params()) : Promise<any> {
    const url: string = baseUrl + endpoint + create_url_formatted_params(params)
    console.log(url)

    fetch(url,{
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: jsonBody
    })
    .then(response => response.json())
    .then(result => {
        console.log("Success", result)
        return result
    })

    return null
}