import requests
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, parser_classes, permission_classes, authentication_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import Product, Inventory
from .serializers import ProductSerializer, InventorySerializer, ProductCreateSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from permission.permissions import HasEntityPermission

@swagger_auto_schema(method='get', responses={200: ProductSerializer(many=True)})
@api_view(['GET'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def product_list(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)

product_list.entity_name = 'products'

@swagger_auto_schema(method='post', request_body=ProductCreateSerializer, consumes=['multipart/form-data'], responses={201: ProductCreateSerializer, 400: 'Bad Request'})
@api_view(['POST'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([MultiPartParser, FormParser])
def product_create_with_inventory(request):
    serializer = ProductCreateSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

product_create_with_inventory.entity_name = 'products'

@swagger_auto_schema(method='post', request_body=ProductSerializer, consumes=['multipart/form-data'], responses={201: ProductSerializer, 400: 'Bad Request'})
@api_view(['POST'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([MultiPartParser, FormParser])
def product_create(request):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        user = request.user if request.user.is_authenticated else None
        serializer.save(created_by=user)
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

product_create.entity_name = 'products'

@swagger_auto_schema(method='put', request_body=ProductSerializer, consumes=['multipart/form-data'], responses={200: ProductSerializer, 400: 'Bad Request', 404: 'Not Found'})
@api_view(['PUT'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
@parser_classes([MultiPartParser, FormParser])
def update_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    serializer = ProductSerializer(product, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)

update_product.entity_name = 'products'

@swagger_auto_schema(method='delete', responses={204: 'No Content', 404: 'Not Found'})
@api_view(['DELETE'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    return Response({'message': 'Deleted successfully'}, status=204)

delete_product.entity_name = 'products'
# ─── Inventory CRUD ──────────────────────────────────────────────────────────

@swagger_auto_schema(method='get', responses={200: InventorySerializer(many=True)})
@api_view(['GET'])
def inventory_list(request):
    if request.method == 'GET':
        inventory = Inventory.objects.all()
        serializer = InventorySerializer(inventory, many=True)
        return Response(serializer.data)

@swagger_auto_schema(method='post', request_body=InventorySerializer, responses={201: InventorySerializer, 400: 'Bad Request'})
@api_view(['POST'])
def inventory_create(request):
    if request.method == 'POST':
        serializer = InventorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

@swagger_auto_schema(method='put', request_body=InventorySerializer, responses={200: InventorySerializer, 400: 'Bad Request', 404: 'Not Found'})
@api_view(['PUT'])
def update_inventory(request, pk):
    inventory = get_object_or_404(Inventory, pk=pk)
    if request.method == 'PUT':
        serializer = InventorySerializer(inventory, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

@swagger_auto_schema(method='delete', responses={204: 'No Content', 404: 'Not Found'})
@api_view(['DELETE'])
def delete_inventory(request, pk):
    inventory = get_object_or_404(Inventory, pk=pk)
    if request.method == 'DELETE':
        inventory.delete()
        return Response({'message': 'Deleted successfully'}, status=204)

# ─── InventoryLog CRUD ────────────────────────────────────────────────────────

from .models import InventoryLog
from .serializers import InventoryLogSerializer

@swagger_auto_schema(method='get', responses={200: InventoryLogSerializer(many=True)})
@api_view(['GET'])
def inventory_log_list(request):
    if request.method == 'GET':
        logs = InventoryLog.objects.all()
        serializer = InventoryLogSerializer(logs, many=True)
        return Response(serializer.data)

@swagger_auto_schema(method='post', request_body=InventoryLogSerializer, responses={201: InventoryLogSerializer, 400: 'Bad Request'})
@api_view(['POST'])
def inventory_log_create(request):
    if request.method == 'POST':
        serializer = InventoryLogSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

@swagger_auto_schema(method='put', request_body=InventoryLogSerializer, responses={200: InventoryLogSerializer, 400: 'Bad Request', 404: 'Not Found'})
@api_view(['PUT'])
def update_inventory_log(request, pk):
    log = get_object_or_404(InventoryLog, pk=pk)
    if request.method == 'PUT':
        serializer = InventoryLogSerializer(log, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

# ─── Weather API ──────────────────────────────────────────────────────────

@swagger_auto_schema(
    method='get',
    manual_parameters=[
        openapi.Parameter('city', openapi.IN_QUERY, description="City name", type=openapi.TYPE_STRING, required=True)
    ],
    responses={200: 'Weather Data', 400: 'Bad Request', 404: 'City Not Found'}
)
@api_view(['GET'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def get_weather(request):
    city = request.query_params.get('city')
    if not city:
        return Response({"error": "Please provide a city name"}, status=400)

    # Use Nominatim for geocoding to support any city in India
    headers = {'User-Agent': 'DjangoApp/1.0'}
    try:
        geocode_url = f"https://nominatim.openstreetmap.org/search?q={city}, India&format=json&limit=1"
        geo_res = requests.get(geocode_url, headers=headers)
        geo_data = geo_res.json()
        
        if not geo_data:
            return Response({"error": f"City '{city}' not found in India."}, status=404)
            
        lat = geo_data[0]['lat']
        lon = geo_data[0]['lon']
        city_name = geo_data[0].get('name', city.capitalize())
        
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m"
        
        response = requests.get(url)
        data = response.json()
        current = data.get('current')
        return Response({
            "city": city_name,
            "temperature": current.get('temperature_2m'),
            "humidity": f"{current.get('relative_humidity_2m')}%",
        })
    except Exception as e:
        return Response({"error": f"Failed to fetch weather: {str(e)}"}, status=500)

get_weather.entity_name = 'weather'

# ─── Direction APIs ──────────────────────────────────────────────────────────


@swagger_auto_schema(
    method='get',
    manual_parameters=[
        openapi.Parameter('startcity', openapi.IN_QUERY, description="Starting city name", type=openapi.TYPE_STRING, required=True),
        openapi.Parameter('endcity', openapi.IN_QUERY, description="Destination city name", type=openapi.TYPE_STRING, required=True)
    ],
    responses={200: 'Routing Data', 400: 'Bad Request', 404: 'City Not Found'}
)
@api_view(['GET'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def get_city_distance_duration(request):
    startcity = request.query_params.get('startcity')
    endcity = request.query_params.get('endcity')

    if not startcity or not endcity:
        return Response({"error": "Please provide both startcity and endcity"}, status=400)

    headers = {'User-Agent': 'DjangoApp/1.0'}
    
    try:
        # Geocode startcity
        start_res = requests.get(f'https://nominatim.openstreetmap.org/search?q={startcity}&format=json&limit=1', headers=headers)
        start_data = start_res.json()
        if not start_data:
            return Response({"error": f"Could not find coordinates for {startcity}"}, status=404)
        start_lat, start_lon = start_data[0]['lat'], start_data[0]['lon']

        # Geocode endcity
        end_res = requests.get(f'https://nominatim.openstreetmap.org/search?q={endcity}&format=json&limit=1', headers=headers)
        end_data = end_res.json()
        if not end_data:
            return Response({"error": f"Could not find coordinates for {endcity}"}, status=404)
        end_lat, end_lon = end_data[0]['lat'], end_data[0]['lon']

        # Get route from OSRM
        url = f"http://router.project-osrm.org/route/v1/driving/{start_lon},{start_lat};{end_lon},{end_lat}?overview=false"
        route_res = requests.get(url)
        route_data = route_res.json()

        if route_data.get('code') != 'Ok':
            return Response({"error": "Could not calculate route between these cities"}, status=400)

        route = route_data['routes'][0]
        distance_km = round(route['distance'] / 1000, 2)
        
        # Convert duration (seconds) to hours and minutes
        duration_seconds = route['duration']
        hours = int(duration_seconds // 3600)
        minutes = int((duration_seconds % 3600) // 60)
        
        if hours > 0:
            duration_str = f"{hours} hours {minutes} mins"
        else:
            duration_str = f"{minutes} mins"

        return Response({
            "startcity": startcity,
            "endcity": endcity,
            "distance_in_kms": distance_km,
            "duration": duration_str
        })

    except Exception as e:
        return Response({"error": f"An error occurred: {str(e)}"}, status=500)

get_city_distance_duration.entity_name = 'products'


@swagger_auto_schema(
    method='get',
    manual_parameters=[
        openapi.Parameter('start_lat', openapi.IN_QUERY, description="Start latitude", type=openapi.TYPE_NUMBER, required=True),
        openapi.Parameter('start_lon', openapi.IN_QUERY, description="Start longitude", type=openapi.TYPE_NUMBER, required=True),
        openapi.Parameter('end_lat', openapi.IN_QUERY, description="End latitude", type=openapi.TYPE_NUMBER, required=True),
        openapi.Parameter('end_lon', openapi.IN_QUERY, description="End longitude", type=openapi.TYPE_NUMBER, required=True)
    ],
    responses={200: 'Routing Data', 400: 'Bad Request'}
)
@api_view(['GET'])
@authentication_classes([SessionAuthentication, BasicAuthentication, JWTAuthentication])
@permission_classes([HasEntityPermission])
def get_direction_by_lat_lon(request):
    start_lat = request.query_params.get('start_lat')
    start_lon = request.query_params.get('start_lon')
    end_lat = request.query_params.get('end_lat')
    end_lon = request.query_params.get('end_lon')

    if not all([start_lat, start_lon, end_lat, end_lon]):
        return Response({"error": "Please provide start_lat, start_lon, end_lat, and end_lon"}, status=400)

    headers = {'User-Agent': 'DjangoApp/1.0'}
    
    def get_city_name(lat, lon):
        try:
            res = requests.get(f"https://nominatim.openstreetmap.org/reverse?lat={lat}&lon={lon}&format=json", headers=headers)
            address = res.json().get('address', {})
            return address.get('city') or address.get('town') or address.get('village') or address.get('county') or f"{lat}, {lon}"
        except:
            return f"{lat}, {lon}"

    try:
        startcity = get_city_name(start_lat, start_lon)
        endcity = get_city_name(end_lat, end_lon)

        # Get route from OSRM
        url = f"http://router.project-osrm.org/route/v1/driving/{start_lon},{start_lat};{end_lon},{end_lat}?overview=false"
        route_res = requests.get(url)
        route_data = route_res.json()

        if route_data.get('code') != 'Ok':
            return Response({"error": "Could not calculate route between these coordinates"}, status=400)

        route = route_data['routes'][0]
        distance_km = round(route['distance'] / 1000, 2)
        
        # Convert duration (seconds) to hours and minutes
        duration_seconds = route['duration']
        hours = int(duration_seconds // 3600)
        minutes = int((duration_seconds % 3600) // 60)
        
        if hours > 0:
            duration_str = f"{hours} hours {minutes} mins"
        else:
            duration_str = f"{minutes} mins"

        return Response({
            "startcity": startcity,
            "endcity": endcity,
            "distance_in_kms": distance_km,
            "duration": duration_str
        })

    except Exception as e:
        return Response({"error": f"An error occurred: {str(e)}"}, status=500)

get_direction_by_lat_lon.entity_name = 'products'


