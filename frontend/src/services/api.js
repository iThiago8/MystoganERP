import axios from "axios";

// Em producao o build recebe VITE_API_URL="/" e chama a API na mesma origem.
// Sem a variavel (dev com `npm run dev`), aponta para o backend local.
const api = axios.create({
    baseURL: import.meta.env.VITE_API_URL || "http://127.0.0.1:8000",
});

api.interceptors.request.use((config) => {
    const token = localStorage.getItem("mystogan:access-token");

    if (token) {
        config.headers.Authorization = `Bearer ${token}`;
    }

    return config;
});

export default api;
