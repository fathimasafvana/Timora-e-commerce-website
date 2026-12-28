
import { useEffect, useState } from "react";
import api from "../services/api";

function Home() {

    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    useEffect(() => {

        const fetchData = async () => {

            try {
                const response = await api.get("test/");

                setData(response.data);

            } catch (error) {

                if (error.response) {
                    setError(
                        "Server Error: " + error.response.status
                    );

                } else if (error.request) {
                    setError(
                        "Backend server is not responding."
                    );

                } else {
                    setError(error.message);
                }

            } finally {
                setLoading(false);
            }
        };

        fetchData();

    }, []);

    if (loading) {
        return <h2>Loading...</h2>;
    }

    if (error) {
        return <h2>{error}</h2>;
    }

    return (
        <div>
            <h1>Welcome to TIMORA</h1>

            <h2>{data.message}</h2>

            <p>Status: {data.status}</p>

            <p>Project: {data.project}</p>

            <p>Technology: {data.technology}</p>
        </div>
    );
}

export default Home;
